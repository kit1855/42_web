# -*- mode: ruby -*-
# vim: set ft=ruby :

# Указываем зеркало для скачивания образов
ENV['VAGRANT_SERVER_URL'] = 'https://vagrant.elab.pro'

Vagrant.configure("2") do |config|

  config.vm.define "web" do |web|
    web.vm.box = "almalinux/9"
    web.vm.hostname = "web"
    web.vm.provider "virtualbox" do |v|
      v.memory = 16384
      v.cpus = 4
    end

    # проброс портов с хостовой машины на виртуалку. 
    # Всё что на хосте будет приходить на эти порты,
    # будет передваться на соответстующие порты виртуалки.
    web.vm.network "forwarded_port", guest: 8081, host: 8081
    web.vm.network "forwarded_port", guest: 8082, host: 8082
    web.vm.network "forwarded_port", guest: 8083, host: 8083

    # просто пусть это будет тут на всякий случай
    web.vm.provision "shell",
      run: "always",
      inline: <<-SHELL
        echo "web"
      SHELL

    web.vm.provision "ansible_local" do |ansible|
      ansible.playbook = "web.yml"
      ansible.inventory_path = "hosts.ini"
      ansible.limit = "all"
      ansible.install = true
    end
  end
end
